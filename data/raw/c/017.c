#include <stdbool.h>
#include <stdio.h>
#include <string.h>
#define LIMIT 64
#define TITLE_SIZE 80
typedef struct{int id;char title[TITLE_SIZE];int priority;bool done;}Task;
bool add_task(Task rows[],size_t *count,int *next_id,const char *title,int priority){
 if(!rows||!count||!next_id||!title||*count>=LIMIT||priority<1||priority>3)return false;
 if(title[0]=='\0'||strlen(title)>=TITLE_SIZE)return false;
 Task *task=&rows[*count];task->id=(*next_id)++;snprintf(task->title,sizeof task->title,"%s",title);task->priority=priority;task->done=false;(*count)++;return true;
}
size_t count_open(const Task rows[],size_t count){size_t n=0;for(size_t i=0;i<count;i++)if(!rows[i].done)n++;return n;}
int main(void){Task rows[LIMIT]={0};size_t count=0;int next_id=1;if(!add_task(rows,&count,&next_id,"Prepare workshop",3))return 1;printf("Open tasks: %zu\n",count_open(rows,count));return 0;}
